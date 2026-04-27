Mainwindow.xaml
<Window x:Class="WpfApp3.MainWindow"
        xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"
        xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml"
        Title="Customer Order Management" Height="450" Width="800"
        WindowStartupLocation="CenterScreen"
        Background="#F5F6FA">

    <Grid Margin="20">
        <Grid.RowDefinitions>
            <RowDefinition Height="Auto"/>
            <RowDefinition Height="*"/>
            <RowDefinition Height="Auto"/>
        </Grid.RowDefinitions>

        <!-- Header -->
        <TextBlock Text="Customer Order Management System"
                   FontSize="22"
                   FontWeight="Bold"
                   Foreground="#2C3E50"
                   HorizontalAlignment="Center"
                   Margin="0,0,0,20"/>

        <!-- DataGrid Section -->
        <DataGrid x:Name="ProductDataGrid"
                  Grid.Row="1"
                  AutoGenerateColumns="False"
                  IsReadOnly="True"
                  HeadersVisibility="Column"
                  AlternatingRowBackground="#F0F0F0"
                  BorderThickness="1"
                  BorderBrush="#BDC3C7"
                  RowHeight="28"
                  FontSize="14"
                  HorizontalAlignment="Stretch"
                  VerticalAlignment="Stretch">

            <DataGrid.Columns>
                <DataGridTextColumn Header="Product ID" Binding="{Binding ProductID}" Width="100"/>
                <DataGridTextColumn Header="Product Name" Binding="{Binding ProductName}" Width="*"/>
                <DataGridTextColumn Header="Category" Binding="{Binding Category}" Width="150"/>
                <DataGridTextColumn Header="Price" Binding="{Binding Price}" Width="120"/>
                <DataGridTextColumn Header="Stock" Binding="{Binding Stock}" Width="100"/>
            </DataGrid.Columns>
        </DataGrid>

        <!-- Buttons Section -->
        <StackPanel Grid.Row="2"
                    Orientation="Horizontal"
                    HorizontalAlignment="Right"
                    Margin="0,20,0,0">

            <Button x:Name="BtnAddProduct"
                    Content="Add Product"
                    Width="110"
                    Height="35"
                    Background="#3498DB"
                    Foreground="White"
                    FontWeight="Bold"
                    BorderThickness="0"
                    Margin="0,0,10,0"
                    Cursor="Hand"
                    Click="BtnAddProduct_Click"/>

            <Button x:Name="BtnExit"
                    Content="Exit"
                    Width="80"
                    Height="35"
                    Background="#E74C3C"
                    Foreground="White"
                    FontWeight="Bold"
                    BorderThickness="0"
                    Cursor="Hand"
                    Click="BtnExit_Click"/>
        </StackPanel>
    </Grid>
</Window>

MainWindow.xaml.cs

using System;
using System.Collections.ObjectModel;
using System.Windows;
using System.Windows.Controls;

namespace WpfApp3
{
    public partial class MainWindow : Window
    {
        public ObservableCollection<Product> Products { get; set; }

        public MainWindow()
        {
            InitializeComponent();
            Products = new ObservableCollection<Product>();
            DataContext = this;
        }

        private void BtnAddProduct_Click(object sender, RoutedEventArgs e)
        {
            AddProduct addWindow = new AddProduct();
            addWindow.Owner = this;

            if (addWindow.ShowDialog() == true)
            {
                Products.Add(addWindow.NewProduct);
            }
        }

        private void BtnExit_Click(object sender, RoutedEventArgs e)
        {
            this.Close();
        }

        private void BtnDelete_Click(object sender, RoutedEventArgs e)
        {
            if (ProductDataGrid.SelectedItem is Product selected)
            {
                Products.Remove(selected);
            }
            else
            {
                MessageBox.Show("Please select a product to delete.", "Delete Product", MessageBoxButton.OK, MessageBoxImage.Information);
            }
        }
    }

    public class Product
    {
        public string ProductName { get; set; } = string.Empty;
        public string Category { get; set; } = string.Empty;
        public decimal Price { get; set; }
        public int Stock { get; set; }
    }
}

App.config
<?xml version="1.0" encoding="utf-8" ?>
<configuration>
	<connectionStrings>
		<add name="StudentDBConnection"
					 connectionString="Data Source=DESKTOP-BUT5USP\SQLEXPRESS;Initial Catalog=StudentsDB;Integrated Security=True"
					 providerName="System.Data.SqlClient" />
	</connectionStrings>
</configuration>